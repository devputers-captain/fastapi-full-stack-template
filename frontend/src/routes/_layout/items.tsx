import { useCustomToast } from "@/hooks/useCustomToast"
import {
    Box,
    Button,
    Heading,
    Input,
    Table,
    Text,
    Textarea,
    VStack
} from "@chakra-ui/react"
import { createFileRoute } from "@tanstack/react-router"
import { useEffect, useState } from "react"

export const Route = createFileRoute("/_layout/items")({
  component: ItemsPage,
})

interface Item {
  id: number
  title: string
  description: string | null
  owner_id: number
}

function ItemsPage() {
  const [items, setItems] = useState<Item[]>([])
  const [isLoading, setIsLoading] = useState(false)
  const [showForm, setShowForm] = useState(false)
  const [editingItem, setEditingItem] = useState<Item | null>(null)
  const [title, setTitle] = useState("")
  const [description, setDescription] = useState("")
  const { showSuccess, showError } = useCustomToast()

  const token = localStorage.getItem("token")

  // Fetch items
  const fetchItems = async () => {
    setIsLoading(true)
    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL}/items`, {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })
      if (response.ok) {
        const data = await response.json()
        setItems(data.data || [])
      }
    } catch (error) {
      showError("Failed to load items")
    } finally {
      setIsLoading(false)
    }
  }

  useEffect(() => {
    fetchItems()
  }, [])

  // Create or update item
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setIsLoading(true)

    try {
      const url = editingItem
        ? `${import.meta.env.VITE_API_URL}/items/${editingItem.id}`
        : `${import.meta.env.VITE_API_URL}/items`

      const method = editingItem ? "PATCH" : "POST"

      const response = await fetch(url, {
        method,
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({ title, description }),
      })

      if (response.ok) {
        showSuccess(editingItem ? "Item updated!" : "Item created!")
        setTitle("")
        setDescription("")
        setEditingItem(null)
        setShowForm(false)
        fetchItems()
      } else {
        throw new Error("Failed to save item")
      }
    } catch (error) {
      showError("Failed to save item")
    } finally {
      setIsLoading(false)
    }
  }

  // Delete item
  const handleDelete = async (id: number) => {
    if (!confirm("Are you sure you want to delete this item?")) return

    setIsLoading(true)
    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL}/items/${id}`, {
        method: "DELETE",
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })

      if (response.ok) {
        showSuccess("Item deleted!")
        fetchItems()
      } else {
        throw new Error("Failed to delete")
      }
    } catch (error) {
      showError("Failed to delete item")
    } finally {
      setIsLoading(false)
    }
  }

  // Edit item
  const handleEdit = (item: Item) => {
    setEditingItem(item)
    setTitle(item.title)
    setDescription(item.description || "")
    setShowForm(true)
  }

  // Cancel form
  const handleCancel = () => {
    setTitle("")
    setDescription("")
    setEditingItem(null)
    setShowForm(false)
  }

  return (
    <VStack gap={6} align="stretch">
      <Box display="flex" justifyContent="space-between" alignItems="center">
        <Box>
          <Heading size="xl" mb={2}>
            Items
          </Heading>
          <Text color="gray.600">Manage your items</Text>
        </Box>
        <Button
          colorScheme="blue"
          onClick={() => setShowForm(!showForm)}
          disabled={isLoading}
        >
          {showForm ? "Cancel" : "Add Item"}
        </Button>
      </Box>

      {/* Create/Edit Form */}
      {showForm && (
        <Box p={6} borderWidth="1px" borderRadius="lg" bg="gray.50">
          <form onSubmit={handleSubmit}>
            <VStack gap={4} align="stretch">
              <Box>
                <Text fontWeight="medium" mb={2}>
                  Title
                </Text>
                <Input
                  value={title}
                  onChange={(e) => setTitle(e.target.value)}
                  placeholder="Enter item title"
                  required
                  bg="white"
                />
              </Box>

              <Box>
                <Text fontWeight="medium" mb={2}>
                  Description
                </Text>
                <Textarea
                  value={description}
                  onChange={(e) => setDescription(e.target.value)}
                  placeholder="Enter item description (optional)"
                  rows={4}
                  bg="white"
                />
              </Box>

              <Box display="flex" gap={3}>
                <Button type="submit" colorScheme="blue" isLoading={isLoading}>
                  {editingItem ? "Update Item" : "Create Item"}
                </Button>
                <Button onClick={handleCancel} disabled={isLoading}>
                  Cancel
                </Button>
              </Box>
            </VStack>
          </form>
        </Box>
      )}

      {/* Items List */}
      <Box borderWidth="1px" borderRadius="lg" overflow="hidden">
        {isLoading && items.length === 0 ? (
          <Box p={8} textAlign="center">
            <Text color="gray.500">Loading...</Text>
          </Box>
        ) : items.length === 0 ? (
          <Box p={8} textAlign="center">
            <Text color="gray.500">No items yet. Create your first item!</Text>
          </Box>
        ) : (
          <Table.Root>
            <Table.Header>
              <Table.Row>
                <Table.ColumnHeader>Title</Table.ColumnHeader>
                <Table.ColumnHeader>Description</Table.ColumnHeader>
                <Table.ColumnHeader>Actions</Table.ColumnHeader>
              </Table.Row>
            </Table.Header>
            <Table.Body>
              {items.map((item) => (
                <Table.Row key={item.id}>
                  <Table.Cell fontWeight="medium">{item.title}</Table.Cell>
                  <Table.Cell>
                    {item.description || <Text color="gray.400">No description</Text>}
                  </Table.Cell>
                  <Table.Cell>
                    <Box display="flex" gap={2}>
                      <Button
                        size="sm"
                        onClick={() => handleEdit(item)}
                        disabled={isLoading}
                      >
                        Edit
                      </Button>
                      <Button
                        size="sm"
                        colorScheme="red"
                        onClick={() => handleDelete(item.id)}
                        disabled={isLoading}
                      >
                        Delete
                      </Button>
                    </Box>
                  </Table.Cell>
                </Table.Row>
              ))}
            </Table.Body>
          </Table.Root>
        )}
      </Box>
    </VStack>
  )
}
